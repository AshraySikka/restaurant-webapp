from django import forms
from django.utils import timezone
from django.forms import modelformset_factory
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
import datetime as dt

from restaurant import models

User = get_user_model() # returns the custom User model configured in settings


class RestaurantForm(forms.ModelForm):
    """
    Restaurant create/edit form.
    Owner enters a plain text address instead of raw lat/lng.
    Geocoding happens in the view when the form is saved.
    """
    address = forms.CharField(
        max_length=255,
        widget=forms.TextInput(attrs={
            'placeholder': 'e.g. 300 Centre St, Calgary, AB',
            'class': 'form-input'
        }),
        help_text='Enter the full street address. Coordinates will be set automatically.'
    )

    class Meta:
        model = models.Restaurant
        fields = ['name', 'address', 'phone_number', 'opening_time', 'closing_time']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-input'}),
            'opening_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-input'}),
            'closing_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-input'}),
        }


class CustomerSignUpForm(UserCreationForm):
    phone_number = forms.CharField(max_length=10)
    address = forms.CharField(widget=forms.Textarea)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password1', 'password2', 'phone_number', 'address']
        # uses inbuilt AbstractUser fields alongside custom phone_number and address


class CustomerEditForm(forms.ModelForm):
    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    email = forms.EmailField()
    password1 = forms.CharField(
        label='New Password',
        widget=forms.PasswordInput,
        required=False  # not required so customer can update other fields without changing password
    )
    password2 = forms.CharField(
        label='Confirm New Password',
        widget=forms.PasswordInput,
        required=False
    )

    class Meta:
        model = models.Customer
        fields = ['phone_number', 'address']

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')

        # only validate passwords if the customer is trying to change them
        if password1 or password2:
            if password1 != password2:
                raise forms.ValidationError('Passwords do not match.')
        return cleaned_data


class StaffSignUpForm(UserCreationForm):
    phone_number = forms.CharField(max_length=10)
    address = forms.CharField(widget=forms.Textarea)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password1', 'password2', 'phone_number', 'address']
        # uses inbuilt AbstractUser fields alongside custom phone_number and address


class AddStaffForm(forms.ModelForm):
    class Meta:
        model = models.StaffInvite
        fields = ['email', 'role']
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'staff@urbanspark.com'}),
            'role': forms.Select(attrs={'class': 'form-input'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # exclude Customer from staff invite roles, customers register through normal signup
        self.fields['role'].choices = [
            (value, label) for value, label in models.User.Role.choices
            if value != models.User.Role.CUSTOMER
        ]


class CategoryForm(forms.ModelForm):
    class Meta:
        model = models.Category
        fields = ['name']


class TableForm(forms.ModelForm):
    class Meta:
        model = models.Table
        fields = ['label', 'seats']


class TagForm(forms.ModelForm):
    class Meta:
        model = models.Tag
        fields = ['name']


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = models.MenuItem
        fields = ['category', 'name', 'description', 'price', 'image']


class OrderForm(forms.ModelForm):
    POINTS_CHOICES = [
        (False, 'Do not use loyalty points'),
        (True, 'Use loyalty points for a discount'),
    ]

    redeem_points = forms.ChoiceField(
        choices=POINTS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-input', 'id': 'id_redeem_points'}),
        required=False,
        label='Loyalty Points'
    )

    class Meta:
        model = models.Order
        fields = ['order_type', 'delivery_address', 'special_instruction']
        widgets = {
            'delivery_address': forms.TextInput(attrs={
                'placeholder': 'Required for delivery orders only',
                'class': 'review-input'
            }),
            'special_instruction': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Any special requests or dietary notes',
                'class': 'review-input'
            }),
        }

    def clean(self):
        # delivery address is required if order type is delivery
        cleaned_data = super().clean()
        order_type = cleaned_data.get('order_type')
        delivery_address = cleaned_data.get('delivery_address')

        if order_type == models.Order.OrderType.DELIVERY and not delivery_address:
            raise forms.ValidationError('Delivery address is required for delivery orders.')

        return cleaned_data


class ReservationForm(forms.ModelForm):
    """
    Reservation form.
    Guest fields (name, email, phone) are hidden when a logged-in customer is passed via the user kwarg.
    Table selection is handled via the floor plan grid in the template, not a dropdown.
    All datetime comparisons are timezone-aware to prevent UTC vs local time mismatches.
    """
   
    DURATION_CHOICES = [
        (30, '30 minutes'),
        (60, '1 hour'),
        (90, '1 hour 30 minutes'),
        (120, '2 hours'),
    ]

    duration = forms.ChoiceField(
        choices=DURATION_CHOICES,
        widget=forms.Select(attrs={'class': 'review-input', 'id': 'slot-duration'}),
        initial=60
    )
    class Meta:
        model = models.Reservation
        fields = [
            'restaurant', 'reservation_datetime', 'duration', 'party_size',
            'guest_name', 'guest_email', 'guest_phone_number', 'table'
        ]
        labels = {
            'reservation_datetime': 'Date and Time',
        }
        widgets = {
            'reservation_datetime': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'review-input'
            }),
            'party_size': forms.NumberInput(attrs={
                'class': 'review-input',
                'min': 1,
                'max': 20
            }),
            'guest_name': forms.TextInput(attrs={
                'placeholder': 'Full name (required)',
                'class': 'review-input'
            }),
            'guest_email': forms.EmailInput(attrs={
                'placeholder': 'Email address (required)',
                'class': 'review-input'
            }),
            'guest_phone_number': forms.TextInput(attrs={
                'placeholder': 'Phone number (required)',
                'class': 'review-input'
            }),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

        # logged in customers do not need to fill in guest contact fields
        if user and user.is_authenticated and user.role == models.User.Role.CUSTOMER:
            self.fields['guest_name'].required = False
            self.fields['guest_name'].widget = forms.HiddenInput()
            self.fields['guest_email'].required = False
            self.fields['guest_email'].widget = forms.HiddenInput()
            self.fields['guest_phone_number'].required = False
            self.fields['guest_phone_number'].widget = forms.HiddenInput()
        else:
            # guests must provide all contact info
            self.fields['guest_name'].required = True
            self.fields['guest_email'].required = True
            self.fields['guest_phone_number'].required = True

    def _make_aware(self, naive_dt):
        """
        Converts a naive datetime to an aware one using the current timezone.
        Django forms return naive datetimes from DateTimeInput so we must do
        this before any comparison against timezone.now() which is always aware.
        """
        if naive_dt is None:
            return None
        if timezone.is_aware(naive_dt):
            return naive_dt
        return timezone.make_aware(naive_dt)

    def clean(self):
        cleaned_data = super().clean()
        reservation_datetime_raw = cleaned_data.get('reservation_datetime')
        party_size = cleaned_data.get('party_size')
        table = cleaned_data.get('table')
        restaurant = cleaned_data.get('restaurant')

        # convert to aware datetime before any comparison to avoid UTC vs local mismatch
        reservation_datetime = self._make_aware(reservation_datetime_raw)

        # replace the raw naive value with the aware one so the view receives it correctly
        if reservation_datetime:
            cleaned_data['reservation_datetime'] = reservation_datetime

        # block reservations in the past
        if reservation_datetime and reservation_datetime < timezone.now():
            raise forms.ValidationError('Reservation time cannot be in the past.')

        # block party sizes over 20
        if party_size and party_size > 20:
            raise forms.ValidationError('Maximum party size is 20. For larger groups please contact us directly.')

        # table must seat at least as many as the party size
        if table and party_size and table.seats < party_size:
            raise forms.ValidationError(
                f'This table only seats {table.seats} people. Please select a larger table or reduce party size.'
            )

        # reservation time must fall within restaurant opening and closing hours
        if reservation_datetime and restaurant:
            reservation_time = reservation_datetime.time()
            if reservation_time < restaurant.opening_time or reservation_time >= restaurant.closing_time:
                raise forms.ValidationError(
                    f'Reservations must be between {restaurant.opening_time.strftime("%I:%M %p")} '
                    f'and {restaurant.closing_time.strftime("%I:%M %p")}.'
                )

        # block reservations within 30 minutes of closing time (scope doc TC-24)
        # closing_cutoff is built from the reservation date and the restaurant closing time
        # both sides of the comparison are made aware to avoid timezone errors
        if reservation_datetime and restaurant:
            closing_naive = dt.datetime.combine(
                reservation_datetime.date(),
                restaurant.closing_time
            ) - dt.timedelta(minutes=30)
            closing_cutoff = self._make_aware(closing_naive)
            if reservation_datetime >= closing_cutoff:
                raise forms.ValidationError(
                    f'Reservations cannot be made within 30 minutes of closing time '
                    f'({restaurant.closing_time.strftime("%I:%M %p")}).'
                )
            
        # block reservations where start time + duration exceeds closing time
        # e.g. a 9:00pm booking with 120 min duration at a restaurant closing at 10:00pm
        if reservation_datetime and restaurant:
            duration_mins = int(cleaned_data.get('duration') or 120)
            end_time = reservation_datetime + dt.timedelta(minutes=duration_mins)
            closing_today = dt.datetime.combine(
                reservation_datetime.date(),
                restaurant.closing_time
            )
            closing_aware = self._make_aware(closing_today)
            if end_time > closing_aware:
                raise forms.ValidationError(
                    f'Your reservation would end after closing time ({restaurant.closing_time.strftime("%I:%M %p")}). '
                    f'Please choose an earlier time or shorter duration.'
                )
            
        # table is required, customer must select one from the floor plan grid
        if not table:
            raise forms.ValidationError('Please select a table from the floor plan.')

        return cleaned_data


class InventoryForm(forms.ModelForm):
    class Meta:
        model = models.Inventory
        fields = ['ingredient_name', 'current_level', 'unit', 'reorder_level']
        widgets = {
            'ingredient_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g. Beef Patties'
            }),
            'current_level': forms.NumberInput(attrs={
                'class': 'form-input',
                'step': '0.01',
                'min': '0',
                'placeholder': 'e.g. 50.00'
            }),
            'unit': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g. kg, litres, units'
            }),
            'reorder_level': forms.NumberInput(attrs={
                'class': 'form-input',
                'step': '0.01',
                'min': '0',
                'placeholder': 'e.g. 10.00'
            }),
        }
        labels = {
            'ingredient_name': 'Ingredient Name',
            'current_level': 'Current Stock Level',
            'unit': 'Unit of Measurement',
            'reorder_level': 'Reorder At (Low Stock Threshold)',
        }


class TablePositionForm(forms.ModelForm):

    # x and y are defined outside Meta because they are not actual Table model fields
    x = forms.IntegerField(
        min_value=0,
        max_value=15,
        widget=forms.NumberInput(attrs={'placeholder': 'Column (0-14)'})
    )
    y = forms.IntegerField(
        min_value=0,
        max_value=12,
        widget=forms.NumberInput(attrs={'placeholder': 'Row (0-12)'})
    )

    class Meta:
        models = models.Table
        fields = ['label', 'seats']
        widget = {
            # readonly lets owner see the table label and seat count but not change them in the layout editor
            'label': forms.TextInput(attrs={'readonly': 'readonly'}),
            'seats': forms.NumberInput(attrs={'readonly': 'readonly'})
        }


TableLayoutFormSet = modelformset_factory(
    models.Table,
    form=TablePositionForm,
    extra=0  # no blank forms, only shows forms for tables that already exist
)


class StaffEditForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-input'})
    )
    last_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-input'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-input'})
    )
    phone_number = forms.CharField(
        max_length=20, required=False,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. 4031234567'})
    )
    shift_start = forms.TimeField(
        required=False,
        widget=forms.TimeInput(attrs={'type': 'time', 'class': 'form-input'}),
        label='Shift Start'
    )
    shift_end = forms.TimeField(
        required=False,
        widget=forms.TimeInput(attrs={'type': 'time', 'class': 'form-input'}),
        label='Shift End'
    )

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'shift_start', 'shift_end', 'is_active_staff']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # is_active_staff is rendered as a toggle switch in the template
        self.fields['is_active_staff'].label = 'Staff Active'
        self.fields['is_active_staff'].help_text = 'Uncheck to deactivate this staff member.'