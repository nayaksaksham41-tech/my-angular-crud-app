import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ItemService, Item } from '../../services/item.service';
import { timeout } from 'rxjs/operators';

@Component({
  selector: 'app-item-list',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './item-list.component.html',
  styleUrls: ['./item-list.component.css']
})
export class ItemListComponent implements OnInit {
  items: Item[] = [];
  showForm = false;
  editingId: string | null = null;
  formData = {
    name: '',
    description: ''
  };
  loading = false;
  error = '';

  constructor(private itemService: ItemService, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.loadItems();
  }

  loadItems(): void {
    this.loading = true;
    this.error = '';
    console.log('Loading items from:', 'http://localhost:5000/api/items');
    this.itemService.getItems().pipe(
      timeout(5000)
    ).subscribe({
      next: (data) => {
        console.log('Items loaded successfully:', data);
        this.items = data || [];
        this.loading = false;
        this.cdr.markForCheck();
      },
      error: (err) => {
        console.error('Error loading items:', err);
        this.error = 'Failed to load items. Make sure the backend is running on port 5000.';
        this.loading = false;
        this.items = [];
        this.cdr.markForCheck();
      },
      complete: () => {
        console.log('Items loading completed');
        this.loading = false;
        this.cdr.markForCheck();
      }
    });
  }

  openForm(): void {
    this.showForm = true;
    this.editingId = null;
    this.formData = { name: '', description: '' };
  }

  closeForm(): void {
    this.showForm = false;
    this.editingId = null;
    this.formData = { name: '', description: '' };
  }

  editItem(item: Item): void {
    this.editingId = item.id;
    this.formData = { name: item.name, description: item.description };
    this.showForm = true;
  }

  saveItem(): void {
    if (!this.formData.name.trim()) {
      this.error = 'Name is required';
      return;
    }

    if (this.editingId) {
      // Update
      this.itemService.updateItem(this.editingId, this.formData).subscribe({
        next: () => {
          this.loadItems();
          this.closeForm();
        },
        error: (err) => {
          this.error = 'Failed to update item';
          console.error(err);
        }
      });
    } else {
      // Create
      this.itemService.createItem(this.formData).subscribe({
        next: () => {
          this.loadItems();
          this.closeForm();
        },
        error: (err) => {
          this.error = 'Failed to create item';
          console.error(err);
        }
      });
    }
  }

  deleteItem(id: string): void {
    if (confirm('Are you sure you want to delete this item?')) {
      this.itemService.deleteItem(id).subscribe({
        next: () => {
          this.loadItems();
        },
        error: (err) => {
          this.error = 'Failed to delete item';
          console.error(err);
        }
      });
    }
  }
}
